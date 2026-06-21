#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SignExtendInfo import SignExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoSignApplyModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    channel: Optional[str] = None
    extend_params: Optional[SignExtendInfo] = None
    freeze_amount: Optional[str] = None
    out_request_no: Optional[str] = None
    partner_id: Optional[str] = None
    preorder_no: Optional[str] = None
    template_id: Optional[str] = None
    timeout_express: Optional[str] = None
