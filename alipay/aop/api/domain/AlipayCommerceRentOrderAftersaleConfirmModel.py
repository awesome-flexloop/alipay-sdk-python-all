#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AftersaleCompensationInfoVO import AftersaleCompensationInfoVO
from alipay.aop.api.domain.AftersaleMediaInfoVO import AftersaleMediaInfoVO
from alipay.aop.api.domain.AftersalePayItemVO import AftersalePayItemVO
from alipay.aop.api.domain.AftersaleRefundItemVO import AftersaleRefundItemVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRentOrderAftersaleConfirmModel(AlipayModel):
    additional_description: Optional[str] = None
    additional_media_list: Optional[List[AftersaleMediaInfoVO]] = None
    aftersale_id: Optional[str] = None
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    compensation_info: Optional[AftersaleCompensationInfoVO] = None
    operation_type: Optional[str] = None
    out_aftersale_id: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_items: Optional[List[AftersalePayItemVO]] = None
    reason_code: Optional[str] = None
    refund_items: Optional[List[AftersaleRefundItemVO]] = None
