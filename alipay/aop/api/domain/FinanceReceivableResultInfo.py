#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FinanceBankAccountInfo import FinanceBankAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinanceReceivableResultInfo(AlipayModel):
    accept_tx_hash: Optional[str] = None
    asset_id: Optional[str] = None
    factoring_account_info: Optional[FinanceBankAccountInfo] = None
    issue_date: Optional[str] = None
    out_asset_id: Optional[str] = None
    review_tx_hash: Optional[str] = None
    submit_tx_hash: Optional[str] = None
