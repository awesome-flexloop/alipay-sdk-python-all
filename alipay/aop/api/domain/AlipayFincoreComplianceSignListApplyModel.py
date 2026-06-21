#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaperSealExtOpenApiRequest import PaperSealExtOpenApiRequest
from alipay.aop.api.domain.PeopleOpenApiDTO import PeopleOpenApiDTO
from alipay.aop.api.domain.SignApproveOpenApiDTO import SignApproveOpenApiDTO
from alipay.aop.api.domain.SignFileOpenApiDTO import SignFileOpenApiDTO
from alipay.aop.api.domain.SignPartyGroupOpenApiDTO import SignPartyGroupOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceSignListApplyModel(AlipayModel):
    applicant: Optional[PeopleOpenApiDTO] = None
    approve_info: Optional[SignApproveOpenApiDTO] = None
    attachments: Optional[List[SignFileOpenApiDTO]] = None
    business_id: Optional[str] = None
    description: Optional[str] = None
    effect_date: Optional[str] = None
    effect_type: Optional[str] = None
    emp_id: Optional[str] = None
    end_date: Optional[str] = None
    end_type: Optional[str] = None
    is_test: Optional[str] = None
    name: Optional[str] = None
    other_sign_groups: Optional[List[SignPartyGroupOpenApiDTO]] = None
    our_sign_group: Optional[SignPartyGroupOpenApiDTO] = None
    paper_seal_ext_request: Optional[PaperSealExtOpenApiRequest] = None
    seal_order: Optional[str] = None
    sign_files: Optional[List[SignFileOpenApiDTO]] = None
    sign_method: Optional[str] = None
    source_system_id: Optional[str] = None
    tenant: Optional[str] = None
    title: Optional[str] = None
