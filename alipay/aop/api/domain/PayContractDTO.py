#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MapTypeParam import MapTypeParam
from alipay.aop.api.domain.PayContractItemDTO import PayContractItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayContractDTO(AlipayModel):
    account_ext_info: Optional[MapTypeParam] = None
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    agreement_no: Optional[str] = None
    agreement_source: Optional[str] = None
    biz_pdcode: Optional[str] = None
    branch_name: Optional[str] = None
    company_code: Optional[str] = None
    currency: Optional[str] = None
    idempotent_no: Optional[str] = None
    ip_role_id: Optional[str] = None
    ip_role_source: Optional[str] = None
    operator_domain_id: Optional[str] = None
    pay_contract_items: Optional[List[PayContractItemDTO]] = None
    payment_type: Optional[str] = None
    pd_code: Optional[str] = None
    sales_product_code: Optional[str] = None
    source: Optional[str] = None
