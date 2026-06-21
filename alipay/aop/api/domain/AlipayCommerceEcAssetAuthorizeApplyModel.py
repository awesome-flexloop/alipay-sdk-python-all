#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcAssetAuthorizeApplyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    asset_type: Optional[str] = None
    auth_type: Optional[str] = None
    ebe_alipay_logon_id: Optional[str] = None
    ent_alipay_logon_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    sign_terminal: Optional[str] = None
