#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerbaseinfoTransferModel(AlipayModel):
    app_origin: Optional[str] = None
    login_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    owner_entity: Optional[str] = None
    partner_domain: Optional[str] = None
    pid: Optional[str] = None
