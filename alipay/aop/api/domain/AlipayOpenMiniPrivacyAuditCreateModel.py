#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SystemPrivacyField import SystemPrivacyField
from alipay.aop.api.domain.UserDefinePrivacyPolicyField import UserDefinePrivacyPolicyField
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPrivacyAuditCreateModel(AlipayModel):
    contact_email: Optional[str] = None
    contact_phone: Optional[str] = None
    public_type: Optional[str] = None
    reply_cycle: Optional[str] = None
    storage_location: Optional[str] = None
    system_privacy_fields: Optional[List[SystemPrivacyField]] = None
    user_define_privacy_fields: Optional[List[UserDefinePrivacyPolicyField]] = None
