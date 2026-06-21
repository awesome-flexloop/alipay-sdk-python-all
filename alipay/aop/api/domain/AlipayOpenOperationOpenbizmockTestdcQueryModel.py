#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AAAAAtest import AAAAAtest
from alipay.aop.api.domain.ManjiangTestComplexOneData import ManjiangTestComplexOneData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockTestdcQueryModel(AlipayModel):
    a: Optional[str] = None
    a_open_id: Optional[str] = None
    a_uid: Optional[str] = None
    aa: Optional[str] = None
    aaaaa: Optional[str] = None
    aaaaa_open_id: Optional[str] = None
    ab: Optional[str] = None
    ac: Optional[str] = None
    ad: Optional[str] = None
    ae: Optional[str] = None
    b: Optional[str] = None
    c: Optional[str] = None
    d: Optional[str] = None
    data: Optional[str] = None
    e: Optional[str] = None
    g: Optional[AAAAAtest] = None
    i: Optional[str] = None
    mn: Optional[AAAAAtest] = None
    open_id: Optional[str] = None
    s: Optional[ManjiangTestComplexOneData] = None
    sss: Optional[str] = None
    uid: Optional[str] = None
    uid_2_open_id: Optional[str] = None
    uid_open_id: Optional[str] = None
