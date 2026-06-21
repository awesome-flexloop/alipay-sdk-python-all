#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceTpapreauthstatusNotifyModel(AlipayModel):
    open_id: Optional[str] = None
    pre_auth_audit_status: Optional[str] = None
    pre_auth_audit_status_msg: Optional[str] = None
    pre_auth_no: Optional[str] = None
    pre_auth_quota: Optional[str] = None
    user_id: Optional[str] = None
