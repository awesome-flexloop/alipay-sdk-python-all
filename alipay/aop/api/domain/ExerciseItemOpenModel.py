#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExerciseItemOpenModelSecond import ExerciseItemOpenModelSecond
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExerciseItemOpenModel(AlipayModel):
    desc: Optional[str] = None
    external_item_id: Optional[str] = None
    item_code: Optional[str] = None
    item_list: Optional[ExerciseItemOpenModelSecond] = None
    name: Optional[str] = None
