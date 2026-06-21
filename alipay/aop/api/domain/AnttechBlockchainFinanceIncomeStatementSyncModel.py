#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.StatementDetaileds import StatementDetaileds
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceIncomeStatementSyncModel(AlipayModel):
    biz_no: Optional[str] = None
    deduction_amount: Optional[str] = None
    detailed_summary_amount: Optional[str] = None
    distribution_pro_no: Optional[str] = None
    distribution_rule_id: Optional[str] = None
    receivable_amount: Optional[str] = None
    statement_detaileds: Optional[StatementDetaileds] = None
    statement_file_id: Optional[str] = None
    statement_issue_date: Optional[str] = None
    statement_no: Optional[str] = None
    statistics_end_date: Optional[str] = None
    statistics_start_date: Optional[str] = None
    supplementary_amount: Optional[str] = None
    trade_id: Optional[str] = None
