#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntiepRightsSendModel(AlipayModel):
    biz_date: Optional[str] = None
    biz_no: Optional[str] = None
    rights_id: Optional[str] = None
    rights_num: Optional[str] = None
    source: Optional[str] = None
    source_detail_type: Optional[str] = None
