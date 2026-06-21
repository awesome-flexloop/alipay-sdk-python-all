#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentEnterpriseCertification(AlipayModel):
    agent_person_cellphone: Optional[str] = None
    agent_person_cert_expire_date: Optional[str] = None
    agent_person_cert_no: Optional[str] = None
    agent_person_cert_start_date: Optional[str] = None
    agent_person_emblem_cert_image_url: Optional[str] = None
    agent_person_face_cert_image_url: Optional[str] = None
    agent_person_name: Optional[str] = None
    appid: Optional[str] = None
    auth_status: Optional[str] = None
    certification_result: Optional[str] = None
    certification_type: Optional[str] = None
    enterprise_address: Optional[str] = None
    enterprise_license_expire_date: Optional[str] = None
    enterprise_license_image_url: Optional[str] = None
    enterprise_license_start_date: Optional[str] = None
    enterprise_name: Optional[str] = None
    gmt_authentication_success: Optional[str] = None
    legal_person_cellphone: Optional[str] = None
    legal_person_cert_expire_date: Optional[str] = None
    legal_person_cert_no: Optional[str] = None
    legal_person_cert_start_date: Optional[str] = None
    legal_person_emblem_cert_image_url: Optional[str] = None
    legal_person_face_cert_image_url: Optional[str] = None
    legal_person_name: Optional[str] = None
    open_id: Optional[str] = None
    org_type: Optional[str] = None
    partner_id: Optional[str] = None
    partner_open_id: Optional[str] = None
    unified_social_credit_code: Optional[str] = None
    user_id: Optional[str] = None
