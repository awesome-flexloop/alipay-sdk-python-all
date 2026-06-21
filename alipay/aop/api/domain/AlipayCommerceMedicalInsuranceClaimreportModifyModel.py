#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IdentityMaterials import IdentityMaterials
from alipay.aop.api.domain.PolicyAccountInfoModel import PolicyAccountInfoModel
from alipay.aop.api.domain.SeltInfoList import SeltInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalInsuranceClaimreportModifyModel(AlipayModel):
    account_info: Optional[PolicyAccountInfoModel] = None
    apply_no: Optional[str] = None
    biz_no: Optional[str] = None
    biz_time: Optional[str] = None
    case_reopened: Optional[str] = None
    case_setl_reapply: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    claim_detail: Optional[str] = None
    claim_no: Optional[str] = None
    claim_rel_policy_no_list: Optional[str] = None
    claim_report_no: Optional[str] = None
    claim_status: Optional[str] = None
    company_type: Optional[str] = None
    identity_materials: Optional[List[IdentityMaterials]] = None
    image_batch_no: Optional[str] = None
    lack_materials_sense: Optional[str] = None
    name: Optional[str] = None
    note_type: Optional[str] = None
    note_url: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    reject_reason: Optional[str] = None
    report_no: Optional[str] = None
    selt_info_list: Optional[List[SeltInfoList]] = None
    settle_ids: Optional[str] = None
    source: Optional[str] = None
    sscr: Optional[str] = None
    submit_no: Optional[str] = None
    total_claim_amount: Optional[str] = None
    user_id: Optional[str] = None
