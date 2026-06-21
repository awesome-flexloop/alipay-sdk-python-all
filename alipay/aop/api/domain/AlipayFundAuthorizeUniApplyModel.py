#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuthBizParam import AuthBizParam
from alipay.aop.api.domain.AuthParticipantInfo import AuthParticipantInfo
from alipay.aop.api.domain.AuthorizeCheckRule import AuthorizeCheckRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundAuthorizeUniApplyModel(AlipayModel):
    apply_expire_time: Optional[str] = None
    auth_biz_param: Optional[AuthBizParam] = None
    auth_expire_time: Optional[str] = None
    authorize_check_rule: Optional[AuthorizeCheckRule] = None
    authorize_link_type: Optional[str] = None
    back_url: Optional[str] = None
    back_url_type: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_info: Optional[AuthParticipantInfo] = None
    principal_info: Optional[AuthParticipantInfo] = None
    product_code: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    third_party_info: Optional[AuthParticipantInfo] = None
