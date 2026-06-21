#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySupervisionAuthorizationApplyModel(AlipayModel):
    apply_request_no: Optional[str] = None
    authorization_list: Optional[str] = None
    biz_scene: Optional[str] = None
    merchant_alipay_open_id: Optional[str] = None
    merchant_alipay_uid: Optional[str] = None
    parent_ext_account_no: Optional[str] = None
