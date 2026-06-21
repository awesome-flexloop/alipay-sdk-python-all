#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiAuthPageSignModel(AlipayModel):
    auth_scene: Optional[str] = None
    external_logon_id: Optional[str] = None
    freeze_amount: Optional[str] = None
    order_title: Optional[str] = None
    out_request_no: Optional[str] = None
    out_sign_no: Optional[str] = None
    seller_id: Optional[str] = None
    timeout_express: Optional[str] = None
