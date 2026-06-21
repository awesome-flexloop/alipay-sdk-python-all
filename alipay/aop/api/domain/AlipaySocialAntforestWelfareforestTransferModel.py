#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntforestWelfareforestTransferModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_no: Optional[str] = None
    energy: Optional[str] = None
    open_id: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
    welfare_forest_id: Optional[str] = None
