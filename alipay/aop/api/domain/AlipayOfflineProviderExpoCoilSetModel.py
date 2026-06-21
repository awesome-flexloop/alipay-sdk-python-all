#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderExpoCoilSetModel(AlipayModel):
    coil_type: Optional[str] = None
    open_id: Optional[str] = None
    page_params: Optional[str] = None
    tag_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
