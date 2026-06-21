#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShellCompanyFeatureDetail(AlipayModel):
    content: Optional[str] = None
    main_title: Optional[str] = None
    sub_title: Optional[str] = None
    update_time: Optional[str] = None
