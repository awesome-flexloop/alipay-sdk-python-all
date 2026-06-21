#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpSpuGeneralInfo(AlipayModel):
    cate_1_code_std: Optional[str] = None
    cate_1_name_std: Optional[str] = None
    cate_2_code_std: Optional[str] = None
    cate_2_name_std: Optional[str] = None
    confidence: Optional[str] = None
    confindence: Optional[str] = None
    item_id: Optional[str] = None
    item_mark_date: Optional[str] = None
    item_name: Optional[str] = None
