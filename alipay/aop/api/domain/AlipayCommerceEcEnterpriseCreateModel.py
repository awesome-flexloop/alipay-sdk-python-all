#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    create_fund_account: Optional[str] = None
    create_iot_group: Optional[str] = None
    enterprise_alias: Optional[str] = None
    enterprise_name: Optional[str] = None
    group_app_id: Optional[str] = None
    identity: Optional[str] = None
    identity_name: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    sign_return_url: Optional[str] = None
    sign_terminal: Optional[str] = None
