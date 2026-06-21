#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IcpSubjectInfo(AlipayModel):
    address: Optional[str] = None
    attachement_materials: Optional[str] = None
    authorization_material: Optional[str] = None
    certificate_address: Optional[str] = None
    certificate_number: Optional[str] = None
    certificate_photo: Optional[str] = None
    certificate_type: Optional[str] = None
    certify_id: Optional[str] = None
    city: Optional[str] = None
    comment: Optional[str] = None
    contact_email: Optional[str] = None
    contact_emergency_phone_number: Optional[str] = None
    contact_phone_number: Optional[str] = None
    directer_certificate_number: Optional[str] = None
    directer_certificate_photo_back: Optional[str] = None
    directer_certificate_photo_front: Optional[str] = None
    directer_certificate_type: Optional[str] = None
    directer_certificate_validate_end: Optional[str] = None
    directer_certificate_validate_start: Optional[str] = None
    directer_name: Optional[str] = None
    district: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
    type: Optional[str] = None
