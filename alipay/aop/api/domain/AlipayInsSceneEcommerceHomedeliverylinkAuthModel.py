#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EcomOrderDTO import EcomOrderDTO
from alipay.aop.api.domain.LogisticsContactAddressDTO import LogisticsContactAddressDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneEcommerceHomedeliverylinkAuthModel(AlipayModel):
    buyer_contact_address: Optional[LogisticsContactAddressDTO] = None
    buyer_id: Optional[str] = None
    order_dto: Optional[EcomOrderDTO] = None
    out_session_expiration: Optional[str] = None
    out_session_id: Optional[str] = None
    partner_org_id: Optional[str] = None
    refund_status: Optional[str] = None
    related_policy_no: Optional[str] = None
    seller_agree_refund_time: Optional[str] = None
    seller_contact_address: Optional[LogisticsContactAddressDTO] = None
    user_client: Optional[str] = None
