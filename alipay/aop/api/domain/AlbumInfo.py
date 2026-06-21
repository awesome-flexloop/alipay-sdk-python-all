#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlbumInfo(AlipayModel):
    album_name: Optional[str] = None
    audit_reject_desc: Optional[str] = None
    latest_audit_status: Optional[str] = None
    out_album_id: Optional[str] = None
    status: Optional[str] = None
