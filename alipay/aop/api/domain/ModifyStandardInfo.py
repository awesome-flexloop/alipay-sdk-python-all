#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetShareSourceInfo import AssetShareSourceInfo
from alipay.aop.api.domain.StandardConditionInfo import StandardConditionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ModifyStandardInfo(AlipayModel):
    add_condition_list: Optional[List[StandardConditionInfo]] = None
    asset_share_source_info: Optional[AssetShareSourceInfo] = None
    consume_mode: Optional[str] = None
    delete_condition_id_list: Optional[str] = None
    modify_condition_list: Optional[List[StandardConditionInfo]] = None
    open_rule_id: Optional[str] = None
    payment_policy: Optional[str] = None
    personal_qrcode_mode: Optional[str] = None
    standard_desc: Optional[str] = None
    standard_id: Optional[str] = None
    standard_name: Optional[str] = None
