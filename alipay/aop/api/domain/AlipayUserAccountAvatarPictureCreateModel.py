#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountAvatarPictureCreateModel(AlipayModel):
    ext_param: Optional[str] = None
    node_code: Optional[str] = None
    scene_code: Optional[str] = None
    template_id: Optional[str] = None
