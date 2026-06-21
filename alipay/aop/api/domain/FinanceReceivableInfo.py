#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FinanceCreditItem import FinanceCreditItem
from alipay.aop.api.domain.FinanceInvoiceInfo import FinanceInvoiceInfo
from alipay.aop.api.domain.FinanceMemberInfo import FinanceMemberInfo
from alipay.aop.api.domain.FinancePurchaseInfo import FinancePurchaseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceReceivableInfo(AlipayModel):
    amount: Optional[str] = None
    core_business_info: Optional[FinanceMemberInfo] = None
    credit_ids: Optional[str] = None
    credit_idxs: Optional[List[FinanceCreditItem]] = None
    currency: Optional[str] = None
    expire_date: Optional[str] = None
    invoice_list: Optional[List[FinanceInvoiceInfo]] = None
    memo: Optional[str] = None
    out_asset_id: Optional[str] = None
    purchase: Optional[FinancePurchaseInfo] = None
    supplier_info: Optional[FinanceMemberInfo] = None
