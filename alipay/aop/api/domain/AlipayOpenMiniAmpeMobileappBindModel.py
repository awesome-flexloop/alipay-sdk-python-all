#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniAmpeMobileappBindModel(AlipayModel):
    app_sign: Optional[str] = None
    mobile_app_id: Optional[str] = None
    product_id_list: Optional[str] = None
    scene_code: Optional[str] = None
