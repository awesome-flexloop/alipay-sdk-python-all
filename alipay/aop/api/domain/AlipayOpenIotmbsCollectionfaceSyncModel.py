#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsCollectionfaceSyncModel(AlipayModel):
    biztid: Optional[str] = None
    collection_state: Optional[str] = None
    face_id: Optional[str] = None
    out_request_id: Optional[str] = None
