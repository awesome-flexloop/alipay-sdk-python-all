#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappServicePublishModel(AlipayModel):
    app_logo: Optional[str] = None
    app_origin: Optional[str] = None
    mini_app_id: Optional[str] = None
    pid: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
