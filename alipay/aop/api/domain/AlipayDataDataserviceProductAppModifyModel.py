#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceProductAppModifyModel(AlipayModel):
    biz_token: Optional[str] = None
    entity_type: Optional[str] = None
    out_item_id: Optional[str] = None
    out_source: Optional[str] = None
    owner_oid: Optional[str] = None
    owner_pid: Optional[str] = None
    principal_tag: Optional[str] = None
    prod_app_id: Optional[str] = None
    src_status: Optional[str] = None
