#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LegalRepresentativeVO import LegalRepresentativeVO
from alipay.aop.api.domain.ManagerVO import ManagerVO
from alipay.aop.api.domain.StockHolderVO import StockHolderVO
from alipay.aop.api.domain.UboVO import UboVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VerifyInfoVO(AlipayModel):
    business_address: Optional[str] = None
    company_name: Optional[str] = None
    ever_org_name: Optional[str] = None
    industry_name: Optional[str] = None
    legal_representative: Optional[LegalRepresentativeVO] = None
    local_tax_no: Optional[str] = None
    logoff_date: Optional[str] = None
    managers: Optional[List[ManagerVO]] = None
    norm_opr_project: Optional[str] = None
    opr_status: Optional[str] = None
    oprt_end_date: Optional[str] = None
    oprt_start_date: Optional[str] = None
    org_actual_cptl: Optional[str] = None
    org_reg_addr: Optional[str] = None
    org_reg_cptl: Optional[str] = None
    org_reg_cptl_curcy: Optional[str] = None
    org_reg_opr_scope: Optional[str] = None
    org_type: Optional[str] = None
    org_website: Optional[str] = None
    permit_opr_project: Optional[str] = None
    registration_country: Optional[str] = None
    registration_date: Optional[str] = None
    registration_no: Optional[str] = None
    revoke_date: Optional[str] = None
    stock_holders: Optional[List[StockHolderVO]] = None
    ubos: Optional[List[UboVO]] = None
    uc_code: Optional[str] = None
