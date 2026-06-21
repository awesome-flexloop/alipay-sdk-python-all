#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsureOrderNotifyModel(AlipayModel):
    certificate_number: Optional[str] = None
    claims_status: Optional[str] = None
    institution_code: Optional[str] = None
    insurant_user_name: Optional[str] = None
    open_id: Optional[str] = None
    product_name: Optional[str] = None
    status: Optional[str] = None
    vas_services_status: Optional[str] = None
