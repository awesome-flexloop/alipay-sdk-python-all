#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialAntforestPlantApplyModel(AlipayModel):
    account_id: Optional[str] = None
    apply_type: Optional[str] = None
    ext_info: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    participant: Optional[str] = None
    project_id: Optional[str] = None
    user_id: Optional[str] = None
