#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgreementFile import AgreementFile
from alipay.aop.api.domain.CarfinGuaranteeInst import CarfinGuaranteeInst
from alipay.aop.api.domain.CarfinMortgageReceivedFile import CarfinMortgageReceivedFile
from alipay.aop.api.domain.Credit import Credit
from alipay.aop.api.domain.LendDrawdown import LendDrawdown
from alipay.aop.api.domain.SupplementCategoryInfo import SupplementCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinLendapplystatusNotifyModel(AlipayModel):
    agreement_file_list: Optional[List[AgreementFile]] = None
    apply_no: Optional[str] = None
    approve_file_list: Optional[List[CarfinMortgageReceivedFile]] = None
    credit_list: Optional[List[Credit]] = None
    drawdown_list: Optional[List[LendDrawdown]] = None
    guarantee_inst: Optional[CarfinGuaranteeInst] = None
    lend_apply_no: Optional[str] = None
    mortgage_channel: Optional[str] = None
    need_change_bind_card: Optional[str] = None
    need_urgent_processing: Optional[str] = None
    out_apply_no: Optional[str] = None
    out_lend_apply_no: Optional[str] = None
    refuse_code: Optional[str] = None
    refuse_msg: Optional[str] = None
    status: Optional[str] = None
    supplement_category_list: Optional[List[SupplementCategoryInfo]] = None
    supplement_reason: Optional[str] = None
    support_lend_before_mortgage: Optional[str] = None
