/* Worldgroup 3.x NT compatibility wrappers for Galactic Empire (MBMGEMP.DLL).
 * Maps MajorBBS 6.2 Btrieve, open-source registration, and GALMSG sendmsg()
 * calls to Worldgroup 3.x NT DFA and GALME APIs.
 */
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#include "gcomm.h"
#include "majorbbs.h"
#include "message.h"
#include "gemain.h"

#ifdef __cplusplus
extern "C" {
#endif

/* Compile-time verification of packed on-disk Btrieve key offsets & sizes
 * against original MBMGE*.DAT headers:
 *   MBMGEUSR.DAT: reclen=246, key0=0(30), key1=30(4), key2=134(4)
 *   MBMGESHP.DAT: reclen=501, key0=0(30), key1=0(30)+30(2)
 *   MBMGEPLT.DAT: reclen=493, key0=0(6),  key1=24(30), key2=6(2)
 *   MBMGEMAL.DAT: reclen=1000, key0=64(30), key1=64(30)+208(2)
 */
typedef char check_warusr_score[offsetof(WARUSR, score) == 30 ? 1 : -1];
typedef char check_warusr_team[offsetof(WARUSR, teamcode) == 134 ? 1 : -1];
typedef char check_shpkey_size[sizeof(SHPKEY) == 32 ? 1 : -1];
typedef char check_warshp_shipno[offsetof(WARSHP, shipno) == 30 ? 1 : -1];
typedef char check_pkey_size[sizeof(PKEY) == 6 ? 1 : -1];
typedef char check_galplnt_type[offsetof(GALPLNT, type) == 6 ? 1 : -1];
typedef char check_galplnt_uid[offsetof(GALPLNT, userid) == 24 ? 1 : -1];
typedef char check_msg_size[sizeof(struct message) == 216 ? 1 : -1];
typedef char check_msg_to[offsetof(struct message, to) == 64 ? 1 : -1];
typedef char check_msg_flags[offsetof(struct message, flags) == 208 ? 1 : -1];

struct secure *secure = NULL;
static struct secure nt_secure_rec;
static char gcr_scratch[4096];

/* Btrieve -> DFA wrappers for MajorBBS 6.2 modules compiled without LAYER.H */
DFAFILE *opnbtv(char *fn, int sz) { return dfaOpen(fn, (USHORT)sz, NULL); }
DFAFILE *omdbtv(char *fn, int sz, int mode) { (void)mode; return dfaOpen(fn, (USHORT)sz, NULL); }
void setbtv(DFAFILE *fp) { dfaSetBlk(fp); }
void rstbtv(void) { dfaRstBlk(); }
long absbtv(void) { return dfaAbs(); }
long cntrbtv(void) { return (long)dfaCountRec(); }
int aabbtv(void *buf, long pos, int key) { return dfaAcqAbs(buf != NULL ? buf : (void *)gcr_scratch, pos, (SHORT)key); }
void updbtv(void *buf) { dfaUpdate(buf); }
void insbtv(void *buf) { dfaInsert(buf); }
int dinsbtv(void *buf) { return dfaInsertDup(buf); }
int dupdbtv(void *buf) { return dfaUpdateDup(buf); }
void delbtv(void) { dfaDelete(); }
void ddelbtv(void) { dfaDelete(); }
void clsbtv(DFAFILE *fp) { if (fp != NULL) dfaClose(fp); }
int stpbtv(void *buf, int op) { return dfaStepLock(buf != NULL ? buf : (void *)gcr_scratch, (USHORT)op, 0); }
int qeqbtv(void *key, int knum) { return dfaQueryEQ(key, (SHORT)knum); }
int qnxbtv(void) { return dfaQueryNX(); }
int qprbtv(void) { return dfaQueryPR(); }
int qlobtv(int knum) { return dfaQueryLO((SHORT)knum); }
int qhibtv(int knum) { return dfaQueryHI((SHORT)knum); }
void gcrbtv(void *buf, int knum) { dfaAbsRec(buf != NULL ? buf : (void *)gcr_scratch, (SHORT)knum); }
int acqbtv(void *buf, void *key, int knum) { return dfaAcqEQ(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void geqbtv(void *buf, void *key, int knum) { dfaGetEQ(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void gnxbtv(void *buf) { dfaGetNX(buf != NULL ? buf : (void *)gcr_scratch); }
void gprbtv(void *buf) { dfaGetPR(buf != NULL ? buf : (void *)gcr_scratch); }
void globtv(void *buf, int knum) { dfaGetLO(buf != NULL ? buf : (void *)gcr_scratch, (SHORT)knum); }
void ghibtv(void *buf, int knum) { dfaGetHI(buf != NULL ? buf : (void *)gcr_scratch, (SHORT)knum); }
void ggebtv(void *buf, void *key, int knum) { dfaGetGE(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void ggtbtv(void *buf, void *key, int knum) { dfaGetGT(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void glebtv(void *buf, void *key, int knum) { dfaGetLE(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void gltbtv(void *buf, void *key, int knum) { dfaGetLT(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
int qgebtv(void *key, int knum) { return dfaQueryGE(key, (SHORT)knum); }
int qgtbtv(void *key, int knum) { return dfaQueryGT(key, (SHORT)knum); }
int qlebtv(void *key, int knum) { return dfaQueryLE(key, (SHORT)knum); }
int qltbtv(void *key, int knum) { return dfaQueryLT(key, (SHORT)knum); }
int anxbtv(void *buf) { return dfaAcqNX(buf != NULL ? buf : (void *)gcr_scratch); }
int aprbtv(void *buf) { return dfaAcqPR(buf != NULL ? buf : (void *)gcr_scratch); }
int alobtv(void *buf, int knum) { return dfaAcqLO(buf != NULL ? buf : (void *)gcr_scratch, (SHORT)knum); }
int ahibtv(void *buf, int knum) { return dfaAcqHI(buf != NULL ? buf : (void *)gcr_scratch, (SHORT)knum); }
int agebtv(void *buf, void *key, int knum) { return dfaAcqGE(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
int agtbtv(void *buf, void *key, int knum) { return dfaAcqGT(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
int alebtv(void *buf, void *key, int knum) { return dfaAcqLE(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
int altbtv(void *buf, void *key, int knum) { return dfaAcqLT(buf != NULL ? buf : (void *)gcr_scratch, key, (SHORT)knum); }
void upvbtv(void *buf, int len) { dfaUpdateV(buf, (USHORT)len); }
void invbtv(void *buf, int len) { dfaInsertV(buf, (USHORT)len); }
void gabbtv(void *buf, long pos, int key) { dfaGetAbs(buf != NULL ? buf : (void *)gcr_scratch, pos, (SHORT)key); }
int slobtv(void *buf) { return dfaStepLO(buf != NULL ? buf : (void *)gcr_scratch); }
int shibtv(void *buf) { return dfaStepHI(buf != NULL ? buf : (void *)gcr_scratch); }
int snxbtv(void *buf) { return dfaStepNX(buf != NULL ? buf : (void *)gcr_scratch); }
int sprbtv(void *buf) { return dfaStepPR(buf != NULL ? buf : (void *)gcr_scratch); }

/* Open-source (MIT) replacement for 16-bit DOS SECURE.C sec_opnbtv().
 * Opens the Btrieve database via DFA and marks the module registered.
 */
struct dfablk *sec_opnbtv(char *datfilnam, int sizostruct, char *seed,
                          int regnum, char *key, int method)
{
    DFAFILE *fp;
    (void)seed;
    (void)regnum;
    (void)key;
    (void)method;

    memset(&nt_secure_rec, 0, sizeof(nt_secure_rec));
    nt_secure_rec.open_stat = 1;
    nt_secure_rec.days_run = -1;
    nt_secure_rec.days_tot = -1;
    strcpy(nt_secure_rec.reg_num, "OPENSOUR");
    secure = &nt_secure_rec;

    fp = dfaOpen(datfilnam, (USHORT)sizostruct, NULL);
    if (fp != NULL) {
        dfaSetBlk(fp);
    }
    return fp;
}

/* ---- Worldgroup 3.x GALME bridge for DOS sendmsg() ---- */

#define GMEWRKSZ 1536
#define MAXADR   256
#define HSTSIZ   57
#ifndef GCMAXFNM
#define GCMAXFNM 13
#endif

struct gme_globid {
    LONG sysid;
    LONG msgid;
};

struct gme_message {
    LONG msgid;
    LONG thrid;
    struct gme_globid gmid;
    USHORT forum;
    CHAR from[MAXADR];
    CHAR to[MAXADR];
    CHAR topic[TPCSIZ];
    CHAR history[HSTSIZ];
    CHAR attname[GCMAXFNM];
    USHORT crdate;
    USHORT crtime;
    struct gme_globid rplto;
    SHORT nrpl;
    LONG flags;
};

VOID inigmerq(VOID *pWork);
VOID clsgmerq(VOID *pWork);
INT valadr(VOID *pWork, const CHAR *from, const CHAR *to, INT flags);
INT gmeSendMsg(VOID *pWork, struct gme_message *msg, const CHAR *text,
               const CHAR *filatt, const CHAR *cclist);

int sendmsg(struct message *msg, char *to) {
    struct gme_message gmsg;
    void *work;
    int rc = 0;

    if (msg == NULL) return 0;
    memset(&gmsg, 0, sizeof(gmsg));
    gmsg.msgid = msg->msgno;
    strncpy(gmsg.from, msg->from, MAXADR - 1);
    strncpy(gmsg.to, (to != NULL && to[0] != '\0') ? to : msg->to, MAXADR - 1);
    strncpy(gmsg.topic, msg->topic, TPCSIZ - 1);
    gmsg.crdate = msg->crdate;
    gmsg.crtime = msg->crtime;

    work = alcmem(GMEWRKSZ);
    if (work != NULL) {
        inigmerq(work);
        if (valadr(work, gmsg.from, gmsg.to, 0)) {
            rc = gmeSendMsg(work, &gmsg, msg->text, "", "");
        }
        clsgmerq(work);
        free(work);
    }
    return rc;
}

#ifdef __cplusplus
}
#endif
