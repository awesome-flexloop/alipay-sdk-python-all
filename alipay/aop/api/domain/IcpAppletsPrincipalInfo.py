#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpAppletsPrincipalInfo(AlipayModel):
    authorization_materials: Optional[str] = None
    certificate_number: Optional[str] = None
    certificate_photo_back: Optional[str] = None
    certificate_photo_front: Optional[str] = None
    certificate_type: Optional[str] = None
    certificate_validate_end: Optional[str] = None
    certificate_validate_start: Optional[str] = None
    commit_letter_materials: Optional[str] = None
    contact_email: Optional[str] = None
    contact_emergency_phone_number: Optional[str] = None
    contact_phone_number: Optional[str] = None
    name: Optional[str] = None
