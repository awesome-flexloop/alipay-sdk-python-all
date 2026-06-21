#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZolozIdentificationCustomerSmilerepoSyncModel(AlipayModel):
    auth_img: Optional[str] = None
    device_num: Optional[str] = None
    scene_code: Optional[str] = None
    zface_info: Optional[str] = None
