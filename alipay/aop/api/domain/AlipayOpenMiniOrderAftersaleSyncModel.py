#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AftersaleAddressInfoDTO import AftersaleAddressInfoDTO
from alipay.aop.api.domain.AftersaleLogisticsInfoDTO import AftersaleLogisticsInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderAftersaleSyncModel(AlipayModel):
    action_code: Optional[str] = None
    aftersale_id: Optional[str] = None
    audit_reason: Optional[str] = None
    audit_status: Optional[str] = None
    logistics_list: Optional[List[AftersaleLogisticsInfoDTO]] = None
    merchant_address_info: Optional[AftersaleAddressInfoDTO] = None
    merchant_agree_refund_amount: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_order_id: Optional[str] = None
    out_refund_request_no_list: Optional[str] = None
    return_delivery_type: Optional[str] = None
    user_id: Optional[str] = None
