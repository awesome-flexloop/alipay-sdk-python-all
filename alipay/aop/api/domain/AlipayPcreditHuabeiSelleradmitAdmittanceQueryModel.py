#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSelleradmitAdmittanceQueryModel(AlipayModel):
    from_app: Optional[str] = None
    partner_id: Optional[str] = None
    payee_alipay_user_id: Optional[str] = None
    request_id: Optional[str] = None
    seller_admit_scene: Optional[str] = None
    stall_code: Optional[str] = None
    sub_merchant_id: Optional[str] = None
