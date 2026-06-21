#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IdentityMaterials import IdentityMaterials
from alipay.aop.api.domain.PostInfo import PostInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceClaimSyncModel(AlipayModel):
    advance_amount: Optional[str] = None
    advance_apply_no: Optional[str] = None
    ant_apply_no: Optional[str] = None
    ant_claim_no: Optional[str] = None
    business_no: Optional[str] = None
    claim_amount: Optional[str] = None
    claim_detail: Optional[str] = None
    claim_no: Optional[str] = None
    claim_status: Optional[str] = None
    claim_status_desc: Optional[str] = None
    claim_type: Optional[str] = None
    company_type: Optional[str] = None
    identity_materials: Optional[List[IdentityMaterials]] = None
    lack_materials_sense: Optional[str] = None
    open_id: Optional[str] = None
    pay_account: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_time: Optional[str] = None
    source: Optional[str] = None
    to_send_info: Optional[PostInfo] = None
    user_id: Optional[str] = None
