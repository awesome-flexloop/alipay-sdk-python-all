#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExerciseItemOpenModelThird import ExerciseItemOpenModelThird
from alipay.aop.api.domain.MeterOpenModel import MeterOpenModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExerciseItemOpenModelSecond(AlipayModel):
    desc: Optional[str] = None
    external_item_id: Optional[str] = None
    item_code: Optional[str] = None
    item_list: Optional[List[ExerciseItemOpenModelThird]] = None
    meter_list: Optional[MeterOpenModel] = None
    name: Optional[str] = None
    parent_item_code: Optional[str] = None
