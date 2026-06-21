#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MccQueryInfo(AlipayModel):
    is_special: Optional[str] = None
    mcc_level_1: Optional[str] = None
    mcc_level_1_name: Optional[str] = None
    mcc_level_2: Optional[str] = None
    mcc_level_2_name: Optional[str] = None
    mcc_requirements: Optional[str] = None
    special_qual_required: Optional[str] = None
