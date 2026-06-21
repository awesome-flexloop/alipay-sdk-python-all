#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AuthorizationPageConfig(AlipayModel):
    logo_url: Optional[str] = None
    main_title: Optional[str] = None
    verify_interval_limit: Optional[str] = None
