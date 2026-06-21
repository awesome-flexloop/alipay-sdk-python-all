#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandContractFacetofaceSignModel(AlipayModel):
    business_license_auth_pic: Optional[str] = None
    business_license_no: Optional[str] = None
    business_license_pic: Optional[str] = None
    contact_email: Optional[str] = None
    contact_mobile: Optional[str] = None
    contact_name: Optional[str] = None
    mcc_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    shop_scene_pic: Optional[str] = None
    shop_sign_board_pic: Optional[str] = None
    special_license_pic: Optional[str] = None
