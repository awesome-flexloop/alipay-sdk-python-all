#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcocheckYzPolicyCheckDetail(AlipayModel):
    app_code: Optional[str] = None
    app_online_check: Optional[str] = None
    mau: Optional[str] = None
    msg_check: Optional[str] = None
    post_check: Optional[str] = None
    scan_check: Optional[str] = None
    searchkeyword_check: Optional[str] = None
    service_apply_check: Optional[str] = None
    service_apply_check_fail_reason: Optional[str] = None
    thirdparty_app_check: Optional[str] = None
    valid_trans_amount: Optional[str] = None
