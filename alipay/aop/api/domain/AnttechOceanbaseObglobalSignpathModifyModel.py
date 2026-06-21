#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseObglobalSignpathModifyModel(AlipayModel):
    alicloud_settlement_mode: Optional[str] = None
    approval_status: Optional[str] = None
    based_on_agency_agreement_flag: Optional[str] = None
    final_customer_sign_other_party_subject_id: Optional[str] = None
    final_customer_sign_other_party_subject_name: Optional[str] = None
    final_customer_sign_subject_id: Optional[str] = None
    final_customer_sign_subject_name: Optional[str] = None
    general_agent_cooperation_type: Optional[str] = None
    leads_code: Optional[str] = None
    leads_other_partners: Optional[str] = None
    leads_other_partners_name: Optional[str] = None
    modifier: Optional[str] = None
    ob_sign_other_party_subject_id: Optional[str] = None
    ob_sign_other_party_subject_name: Optional[str] = None
    our_sign_subject: Optional[str] = None
    sign_path: Optional[str] = None
