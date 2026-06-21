#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UpdateContentExtAttribute import UpdateContentExtAttribute
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateDevicebindUpdatecontextModel(AlipayModel):
    device_sn: Optional[str] = None
    ext_params: Optional[UpdateContentExtAttribute] = None
