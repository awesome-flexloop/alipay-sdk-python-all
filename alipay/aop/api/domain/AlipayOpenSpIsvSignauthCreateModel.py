#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IsvAuthSceneInfo import IsvAuthSceneInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpIsvSignauthCreateModel(AlipayModel):
    isv_auth_scene_infos: Optional[List[IsvAuthSceneInfo]] = None
    merchant_logon_id: Optional[str] = None
    need_app_auth: Optional[str] = None
    sign_order_no: Optional[str] = None
