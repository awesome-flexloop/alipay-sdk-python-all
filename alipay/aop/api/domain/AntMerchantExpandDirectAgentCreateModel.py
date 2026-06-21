#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DirectAddressInfo import DirectAddressInfo
from alipay.aop.api.domain.MerchantContact import MerchantContact
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandDirectAgentCreateModel(AlipayModel):
    auth_app_id: Optional[str] = None
    business_license_mobile: Optional[str] = None
    business_license_no: Optional[str] = None
    business_license_pic: Optional[str] = None
    contact_info: Optional[MerchantContact] = None
    date_limitation: Optional[str] = None
    external_id: Optional[str] = None
    leads_id: Optional[str] = None
    long_term: Optional[str] = None
    mcc_code: Optional[str] = None
    merchant_account: Optional[str] = None
    out_biz_no: Optional[str] = None
    shop_address: Optional[DirectAddressInfo] = None
    shop_name: Optional[str] = None
    shop_scene_pic: Optional[str] = None
    shop_sign_board_pic: Optional[str] = None
    special_license_pic: Optional[str] = None
