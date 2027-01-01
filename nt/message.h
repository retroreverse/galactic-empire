/* Minimal DOS-compatible message header for MBMGEMP Worldgroup 3.x NT port.
 * struct message is 1-byte packed to 216 bytes (flags at offset 208) so
 * MBMGEMAL.DAT (reclen 1000 = 216 + 784) matches DOS Btrieve key offsets.
 * sendmsg() in wg3_compat.c bridges to Worldgroup 3.x GALME (gmeSendMsg).
 */
#ifndef __MESSAGE_H
#define __MESSAGE_H

#include "gctypdef.h"

#ifdef __cplusplus
extern "C" {
#endif

#ifndef TPCSIZ
#define TPCSIZ 51
#endif
#ifndef AXTSIZ
#define AXTSIZ 57
#endif
#ifndef NVMSIZ
#define NVMSIZ 216
#endif

#pragma option -a1
struct message {
     long msgno;
     char userto[UIDSIZ];
     char from[UIDSIZ];
     char to[UIDSIZ];
     char topic[TPCSIZ];
     char auxtpc[AXTSIZ];
     unsigned short crdate;
     unsigned short crtime;
     short nreply;
     short flags;
     char spare[NVMSIZ - 211];
     char text[1];
};
#pragma option -a.

int sendmsg(struct message *msg, char *to);

#ifdef __cplusplus
}
#endif

#endif /* __MESSAGE_H */
