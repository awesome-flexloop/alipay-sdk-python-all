# -*- coding: utf-8 -*-
"""测试 AlipayResponse。"""
import json

from alipay.aop.api.response.AlipayResponse import AlipayResponse


class TestAlipayResponse:
    """测试响应基类。"""

    def test_parse_basic_fields(self):
        resp = AlipayResponse()
        data = json.dumps({"code": "10000", "msg": "Success"})
        resp.parse_response_content(data)
        assert resp.code == "10000"
        assert resp.msg == "Success"
        assert resp.body == data

    def test_is_success_with_code_10000_no_sub_code(self):
        resp = AlipayResponse()
        resp.parse_response_content(json.dumps({"code": "10000", "msg": "Success"}))
        assert resp.is_success()

    def test_is_not_success_with_bad_code(self):
        resp = AlipayResponse()
        resp.parse_response_content(json.dumps({"code": "40004", "msg": "Business Failed"}))
        assert not resp.is_success()

    def test_is_not_success_with_sub_code(self):
        resp = AlipayResponse()
        resp.parse_response_content(json.dumps({
            "code": "40004",
            "msg": "Business Failed",
            "sub_code": "INVALID_PARAMETER",
            "sub_msg": "参数无效"
        }))
        assert not resp.is_success()

    def test_is_not_success_with_code_10000_but_sub_code(self):
        """code=10000 但有 sub_code 也应视为失败（边界情况）。"""
        resp = AlipayResponse()
        resp.parse_response_content(json.dumps({
            "code": "10000",
            "msg": "Success",
            "sub_code": "ACQ.TRADE_HAS_CLOSE",
        }))
        assert not resp.is_success()

    def test_missing_code_field(self):
        resp = AlipayResponse()
        resp.parse_response_content(json.dumps({"msg": "ok"}))
        assert resp.code is None
        assert not resp.is_success()

    def test_parse_with_sub_fields(self):
        resp = AlipayResponse()
        data = json.dumps({
            "code": "10000",
            "msg": "Success",
            "sub_code": "SUB_OK",
            "sub_msg": "detail"
        })
        resp.parse_response_content(data)
        assert resp.sub_code == "SUB_OK"
        assert resp.sub_msg == "detail"

    def test_http_status_code_default(self):
        resp = AlipayResponse()
        assert resp.http_status_code is None

    def test_success_code_constant(self):
        assert AlipayResponse.SUCCESS_CODE == "10000"
