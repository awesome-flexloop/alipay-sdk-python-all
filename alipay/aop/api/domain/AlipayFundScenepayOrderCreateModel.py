#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayChannelInfoDTO import PayChannelInfoDTO
from alipay.aop.api.domain.QuotaRuleModelDTO import QuotaRuleModelDTO
from alipay.aop.api.domain.ScenePayBusinessParamDTO import ScenePayBusinessParamDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundScenepayOrderCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    business_params: Optional[ScenePayBusinessParamDTO] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    name: Optional[str] = None
    out_biz_no: Optional[str] = None
    pay_channel_info_list: Optional[List[PayChannelInfoDTO]] = None
    product_code: Optional[str] = None
    quota_rule_list: Optional[List[QuotaRuleModelDTO]] = None
    sub_biz_scene: Optional[str] = None
