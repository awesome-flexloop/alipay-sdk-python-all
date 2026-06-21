#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCreditCreditriskDataPutModel(AlipayModel):
    category: Optional[str] = None
    dataorgid: Optional[str] = None
    dataprovider: Optional[str] = None
    entitycode: Optional[str] = None
    entityname: Optional[str] = None
    entitytype: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    objectcontent: Optional[str] = None
    openid: Optional[str] = None
    taskid: Optional[str] = None
