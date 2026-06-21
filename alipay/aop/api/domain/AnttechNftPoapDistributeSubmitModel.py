#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftPoapDistributeSubmitModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_time: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    medal_meta_id: Optional[str] = None
