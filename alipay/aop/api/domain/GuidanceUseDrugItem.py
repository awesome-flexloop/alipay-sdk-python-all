#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuidanceUseDrugItem(AlipayModel):
    drug_name: Optional[str] = None
    drug_num: Optional[str] = None
    drug_specifications: Optional[str] = None
    notice_info: Optional[str] = None
    over_instruction_str: Optional[str] = None
    usage: Optional[str] = None
