#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HonorCouponSendResultDTO import HonorCouponSendResultDTO
from alipay.aop.api.domain.HonorCreditApplyResultDTO import HonorCreditApplyResultDTO
from alipay.aop.api.domain.HonorLendApplyResultDTO import HonorLendApplyResultDTO
from alipay.aop.api.domain.HonorLogoffResultDTO import HonorLogoffResultDTO
from alipay.aop.api.domain.HonorRepayApplyResultDTO import HonorRepayApplyResultDTO
from alipay.aop.api.domain.HonorUnifygwCommonResult import HonorUnifygwCommonResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanHonorOpenapitestQueryModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    coupon_send_result: Optional[HonorCouponSendResultDTO] = None
    credit_apply_no: Optional[str] = None
    credit_apply_result: Optional[HonorCreditApplyResultDTO] = None
    lend_result: Optional[HonorLendApplyResultDTO] = None
    logoff_result: Optional[HonorLogoffResultDTO] = None
    open_id: Optional[str] = None
    repay_result: Optional[HonorRepayApplyResultDTO] = None
    unifygw_result: Optional[HonorUnifygwCommonResult] = None
