#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ErrorDishEntity import ErrorDishEntity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ErrorDishStallEntity(AlipayModel):
    no_set_stall: Optional[List[ErrorDishEntity]] = None
    repeat_set_stall: Optional[List[ErrorDishEntity]] = None
