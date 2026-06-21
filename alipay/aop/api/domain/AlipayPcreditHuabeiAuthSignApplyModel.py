#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAuthSignApplyModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    channel: Optional[str] = None
    freeze_amount: Optional[str] = None
    open_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_sign_no: Optional[str] = None
    seller_id: Optional[str] = None
    template_id: Optional[str] = None
    timeout_express: Optional[str] = None
