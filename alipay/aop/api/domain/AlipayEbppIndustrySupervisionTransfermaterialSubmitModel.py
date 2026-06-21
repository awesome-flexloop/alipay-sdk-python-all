#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionTransfermaterialSubmitModel(AlipayModel):
    alipay_uid: Optional[str] = None
    biz_scene: Optional[str] = None
    confirm_period: Optional[str] = None
    file_ids: Optional[str] = None
    open_id: Optional[str] = None
    out_flow_id: Optional[str] = None
    out_order_no: Optional[str] = None
