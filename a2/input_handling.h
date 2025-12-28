#ifndef _INPUT_HANDLING_H_
#define _INPUT_HANDLING_H_

/* add your include and prototypes here*/

#include <stdio.h>
#include "dyn_survey.h"

Response *read_input(FILE *input, Information *info);
double percentage (int part, int total); 
#endif
