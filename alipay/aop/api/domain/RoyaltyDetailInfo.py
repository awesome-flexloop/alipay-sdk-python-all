#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubMerchant import SubMerchant
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyDetailInfo(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    scene: Optional[str] = None
    trans_in_account_id: Optional[str] = None
    trans_in_account_id_type: Optional[str] = None
    trans_in_account_type: Optional[str] = None
    trans_in_entity_biz_type: Optional[str] = None
    trans_in_entity_id: Optional[str] = None
    trans_in_entity_type: Optional[str] = None
    trans_in_sub_merchant: Optional[SubMerchant] = None
    trans_out_entity_biz_type: Optional[str] = None
    trans_out_entity_id: Optional[str] = None
    trans_out_entity_type: Optional[str] = None
    trans_out_sub_merchant: Optional[SubMerchant] = None
