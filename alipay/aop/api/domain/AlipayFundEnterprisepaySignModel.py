#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundEnterprisepaySignModel(AlipayModel):
    account_name: Optional[str] = None
    appoint_sign_terminal: Optional[str] = None
    biz_scene: Optional[str] = None
    ext_params: Optional[str] = None
    identity: Optional[str] = None
    identity_name: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_entity_id: Optional[str] = None
    out_source: Optional[str] = None
    product_code: Optional[str] = None
