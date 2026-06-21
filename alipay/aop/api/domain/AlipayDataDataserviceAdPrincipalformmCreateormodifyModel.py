#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlimamaPrincipalExtendInfo import AlimamaPrincipalExtendInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdPrincipalformmCreateormodifyModel(AlipayModel):
    alipay_oid: Optional[str] = None
    biz_token: Optional[str] = None
    extend_info: Optional[AlimamaPrincipalExtendInfo] = None
    first_trade_id: Optional[str] = None
    principal_oid: Optional[str] = None
    principal_tag: Optional[str] = None
    second_trade_id: Optional[str] = None
