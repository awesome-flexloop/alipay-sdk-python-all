#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserFacePaySkinInfo(AlipayModel):
    client_version_limit: Optional[str] = None
    expire_date: Optional[str] = None
    name: Optional[str] = None
    setting_link: Optional[str] = None
    skin_id: Optional[str] = None
    status: Optional[str] = None
    thumbnail: Optional[str] = None
