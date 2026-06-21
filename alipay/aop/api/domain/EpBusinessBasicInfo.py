#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EpIndustryModel import EpIndustryModel
from alipay.aop.api.domain.EpStockInfo import EpStockInfo
from alipay.aop.api.domain.ZmEpRegistrationPlaceInfo import ZmEpRegistrationPlaceInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EpBusinessBasicInfo(AlipayModel):
    address: Optional[str] = None
    ajnsrpjnd: Optional[str] = None
    approval_date: Optional[str] = None
    build_date: Optional[str] = None
    business_period_from: Optional[str] = None
    business_period_to: Optional[str] = None
    cancellation_date: Optional[str] = None
    chief_representative: Optional[str] = None
    email: Optional[str] = None
    frdb: Optional[str] = None
    industry_model: Optional[EpIndustryModel] = None
    investors: Optional[str] = None
    jycs: Optional[str] = None
    legal_representative: Optional[str] = None
    legal_representative_or_pe: Optional[str] = None
    manager_scope: Optional[str] = None
    name: Optional[str] = None
    old_name: Optional[str] = None
    operator: Optional[str] = None
    phone: Optional[str] = None
    principal: Optional[str] = None
    province_or_city: Optional[str] = None
    qrdgsj: Optional[str] = None
    registe_organ: Optional[str] = None
    register_status: Optional[str] = None
    registr_id: Optional[str] = None
    registration_capital: Optional[str] = None
    registration_place: Optional[ZmEpRegistrationPlaceInfo] = None
    revocation_date: Optional[str] = None
    sanitized_name: Optional[str] = None
    sent_company_name: Optional[str] = None
    standardized_name: Optional[str] = None
    stock: Optional[List[EpStockInfo]] = None
    type: Optional[str] = None
    type_code: Optional[str] = None
    tyshxydm: Optional[str] = None
    zczbbz: Optional[str] = None
    zxhhr: Optional[str] = None
    zxswhhr: Optional[str] = None
    zxswhhrwpdb: Optional[str] = None
