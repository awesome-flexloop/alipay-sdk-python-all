#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAccountInvitedConvertSyncModel(AlipayModel):
    biz_ext_info: Optional[str] = None
    convert_tag: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene_type: Optional[str] = None
    user_id: Optional[str] = None
    user_token: Optional[str] = None
