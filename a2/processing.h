#ifndef _PROCESSING_H_
#define _PROCESSING_H_

/* add your include and prototypes here*/
#include "dyn_survey.h"

void init_stats(Information *info, Stats *stats);
void accumulate(Information *info, Response *res, Stats *stats);
void free_stats(Information *info, Stats *stats);
void free_info(Information *info);
void free_responses(Response *res, int count);


#endif
